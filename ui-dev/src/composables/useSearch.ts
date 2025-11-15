import { ref } from 'vue'

// Global search state
const searchQuery = ref('')

export function useSearch() {
    const setSearchQuery = (query: string) => {
        console.log('Set search query to:', query)
        searchQuery.value = query
    }

    const clearSearch = () => {
        searchQuery.value = ''
    }

    return {
        searchQuery,
        setSearchQuery,
        clearSearch
    }
} 