/**
 * Tính toán độ tương đồng giữa hai chuỗi sử dụng Levenshtein Distance
 * Trả về giá trị từ 0 (hoàn toàn khác) đến 1 (hoàn toàn giống)
 */
export function calculateSimilarity(str1: string, str2: string): number {
    const s1 = str1.toLowerCase().trim()
    const s2 = str2.toLowerCase().trim()

    if (s1 === s2) return 1
    if (s1.length === 0 || s2.length === 0) return 0

    // Kiểm tra nếu một chuỗi chứa chuỗi kia
    if (s1.includes(s2) || s2.includes(s1)) {
        const longer = s1.length > s2.length ? s1 : s2
        const shorter = s1.length > s2.length ? s2 : s1
        return shorter.length / longer.length * 0.9 // Bonus cho substring match
    }

    // Tính Levenshtein Distance
    const matrix = Array(s2.length + 1).fill(null).map(() => Array(s1.length + 1).fill(null))

    for (let i = 0; i <= s1.length; i++) matrix[0][i] = i
    for (let j = 0; j <= s2.length; j++) matrix[j][0] = j

    for (let j = 1; j <= s2.length; j++) {
        for (let i = 1; i <= s1.length; i++) {
            const indicator = s1[i - 1] === s2[j - 1] ? 0 : 1
            matrix[j][i] = Math.min(
                matrix[j][i - 1] + 1,     // deletion
                matrix[j - 1][i] + 1,     // insertion
                matrix[j - 1][i - 1] + indicator // substitution
            )
        }
    }

    const distance = matrix[s2.length][s1.length]
    const maxLength = Math.max(s1.length, s2.length)

    return (maxLength - distance) / maxLength
}

/**
 * Tìm kiếm và sắp xếp danh sách deck theo độ tương đồng
 */
export interface DeckItem {
    id: number
    name: string
    description?: string
    [key: string]: any
}

export function searchDecks(decks: DeckItem[], query: string): DeckItem[] {
    if (!query.trim()) return decks

    const results = decks.map(deck => ({
        ...deck,
        similarity: calculateSimilarity(deck.name, query)
    }))

    // Lọc những kết quả có độ tương đồng > 0.1 và sắp xếp theo độ tương đồng giảm dần
    return results
        .filter(item => item.similarity > 0.1)
        .sort((a, b) => b.similarity - a.similarity)
        .map(({ similarity, ...deck }) => deck) // Loại bỏ field similarity khỏi kết quả
}

/**
 * Tìm kiếm và sắp xếp danh sách flashcard theo độ tương đồng
 */
export interface FlashcardItem {
    id: number
    deck_id: number
    title: string
    title_back?: string
    type?: string
    type_back?: string
    ipa?: string
    group_name?: string
    group_name_back?: string
    meaning?: string
    meaning_back?: string
    example?: string
    hint?: string
    image_url: string
    created_at: string
    learned_at?: string | null
    reminder_at?: string | null
    [key: string]: any
}

export function searchFlashcards(flashcards: FlashcardItem[], query: string): FlashcardItem[] {
    if (!query.trim()) return flashcards

    const results = flashcards.map(card => {
        // Tính độ tương đồng cho nhiều trường
        const titleSimilarity = calculateSimilarity(card.title || '', query)
        const titleBackSimilarity = calculateSimilarity(card.title_back || '', query)
        const meaningSimilarity = calculateSimilarity(card.meaning || '', query)
        const typeSimilarity = calculateSimilarity(card.type || '', query)

        // Lấy độ tương đồng cao nhất
        const maxSimilarity = Math.max(
            titleSimilarity,
            titleBackSimilarity,
            meaningSimilarity,
            typeSimilarity
        )

        return {
            ...card,
            similarity: maxSimilarity
        }
    })

    // Lọc và sắp xếp
    return results
        .filter(item => item.similarity > 0.1)
        .sort((a, b) => b.similarity - a.similarity)
        .map(({ similarity, ...card }) => card)
}

/**
 * Highlight text matching search query
 */
export function highlightText(text: string, query: string): string {
    if (!query.trim()) return text

    const regex = new RegExp(`(${query.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`, 'gi')
    return text.replace(regex, '<mark class="bg-yellow-200 dark:bg-yellow-600">$1</mark>')
} 