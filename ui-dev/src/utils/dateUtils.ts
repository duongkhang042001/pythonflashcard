/**
 * Format a date to a localized string
 * @param date The date to format
 * @param locale The locale to use for formatting (defaults to 'vi-VN')
 * @returns A formatted date string
 */
export function formatDate(date: Date, locale: string = 'vi-VN'): string {
    return date.toLocaleDateString(locale, {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit'
    });
}
