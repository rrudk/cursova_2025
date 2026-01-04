// 1. Очікуємо завантаження всього контенту
document.addEventListener('DOMContentLoaded', function() {

    // --- ФУНКЦІЯ ЖИВОГО ПОШУКУ ---
    // Працює для будь-якої таблиці, де є поле пошуку з id="tableSearch"
    const searchInput = document.getElementById('tableSearch');
    if (searchInput) {
        searchInput.addEventListener('keyup', function() {
            let filter = this.value.toLowerCase();
            let rows = document.querySelectorAll('table tbody tr');
            
            rows.forEach(row => {
                let text = row.innerText.toLowerCase();
                row.style.display = text.includes(filter) ? '' : 'none';
            });
        });
    }

    // --- АВТОМАТИЧНЕ ПРИХОВУВАННЯ ПОВІДОМЛЕНЬ (Alerts) ---
    // Якщо ви додасте Flash-повідомлення у Flask, вони зникнуть через 3 секунди
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 3000);
    });

    // --- ПІДТВЕРДЖЕННЯ ВИДАЛЕННЯ ---
    // Додатковий шар захисту для всіх кнопок з класом .btn-delete
    const deleteButtons = document.querySelectorAll('.btn-delete');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Ви впевнені, що хочете видалити цей запис?')) {
                e.preventDefault();
            }
        });
    });
});