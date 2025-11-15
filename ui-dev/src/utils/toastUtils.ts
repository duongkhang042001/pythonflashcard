import { toast, type ToastOptions } from 'vue3-toastify';

// Configuration options for toast notifications
const DEFAULT_CONFIG = {
    // Chỉ hiển thị toast khi API call thành công
    SUCCESS_AUTO_CLOSE: 3000,  // 3 giây cho thông báo thành công
    ERROR_AUTO_CLOSE: 5000,    // 5 giây cho thông báo lỗi
    POSITION: 'top-right'      // Vị trí hiển thị mặc định
};

// Hàm thông báo khi API call thành công
export const notifySuccess = (message: string, options?: ToastOptions) => {
    return toast.success(message, {
        icon: '✅',
        autoClose: DEFAULT_CONFIG.SUCCESS_AUTO_CLOSE,
        ...options
    });
};

// Hàm thông báo khi API call thất bại
export const notifyError = (message: string, options?: ToastOptions) => {
    return toast.error(message, {
        icon: '❌',
        autoClose: DEFAULT_CONFIG.ERROR_AUTO_CLOSE,
        ...options
    });
};

// Chỉ sử dụng hàm này cho thông báo quan trọng cho người dùng
export const notifyInfo = (message: string, options?: ToastOptions) => {
    return toast.info(message, {
        icon: 'ℹ️',
        ...options
    });
};

// Chỉ sử dụng hàm này cho cảnh báo quan trọng
export const notifyWarning = (message: string, options?: ToastOptions) => {
    return toast.warning(message, {
        icon: '⚠️',
        ...options
    });
};

// Không sử dụng hàm này nữa để tránh thông báo quá nhiều
export const notifyPlaySound = (text: string) => {
    // Hàm này giờ sẽ không làm gì cả để tránh hiển thị thông báo toast
    return;
};

export const notifyCardAction = (action: string, cardTitle: string) => {
    switch (action) {
        case 'delete':
            return notifyWarning(`Card "${cardTitle}" deleted successfully`, { icon: "🗑️" });
        case 'create':
            return notifySuccess(`Card "${cardTitle}" created successfully`, { icon: "➕" });
        case 'update':
            return notifySuccess(`Card "${cardTitle}" updated successfully`, { icon: "💾" });
        // Không hiển thị toast cho thao tác edit vì nó chỉ điều hướng, không phải API call thành công
        case 'edit':
            return; // Không hiển thị toast
        default:
            return; // Không hiển thị toast cho các hành động không xác định
    }
};

// Deck-related notifications
export const notifyDeckAction = (action: string, deckName: string) => {
    switch (action) {
        case 'delete':
            return notifyWarning(`Deck "${deckName}" deleted successfully`, { icon: "🗑️" });
        case 'create':
            return notifySuccess(`Deck "${deckName}" created successfully`, { icon: "➕" });
        case 'update':
            return notifySuccess(`Deck "${deckName}" updated successfully`, { icon: "💾" });
        // Không hiển thị toast cho thao tác edit vì nó chỉ điều hướng, không phải API call thành công
        case 'edit':
            return; // Không hiển thị toast
        default:
            return; // Không hiển thị toast cho các hành động không xác định
    }
};

// Learning-related notifications - chỉ hiển thị khi thực sự cần thiết
export const notifyLearning = (message: string, options?: ToastOptions) => {
    // Chỉ hiển thị thông báo học tập quan trọng
    if (message.includes('completed') || message.includes('achievement') || message.includes('milestone')) {
        return toast.info(message, {
            icon: "📚",
            ...options
        });
    }
    return; // Không hiển thị những thông báo học tập thông thường
};

// Database-related notifications
export const notifyDatabaseError = (message: string, options?: ToastOptions) => {
    return toast.error(message, {
        icon: "🛑",
        autoClose: DEFAULT_CONFIG.ERROR_AUTO_CLOSE,
        ...options
    });
};
