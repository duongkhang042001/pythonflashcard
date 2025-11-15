import axiosInstance from '../config/axiosInstance';

const API_BASE_URL = '/api/users';

export interface UserProfile {
    id: number;
    email: string;
    name: string;
    avatar_url?: string;
    provider?: string;
    is_active: boolean;
    created_at?: string;
}

export async function getUserProfile(): Promise<UserProfile> {
    try {
        const response = await axiosInstance.get(`${API_BASE_URL}/me`);
        return response.data;
    } catch (error: any) {
        if (error.response && error.response.data) {
            throw new Error(error.response.data.message || 'Failed to fetch user profile');
        }
        throw new Error('Failed to fetch user profile');
    }
}
