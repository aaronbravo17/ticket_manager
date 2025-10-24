
export function formatDate(dateString: Date): string {
    const date = new Date(dateString);
    return date.toLocaleDateString("es-EC", {
        day: "2-digit",
        month: "2-digit",
        year: "numeric",
    });
}