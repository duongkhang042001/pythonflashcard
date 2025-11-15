import axiosInstance from '../config/axiosInstance';

const API_BASE_URL = '/api/cards';

export interface FlashCardData {
    sound?: string;
    id?: number;
    deck_id?: number;
    title: string;
    title_back?: string;
    type?: string;
    type_back?: string;
    ipa?: string;
    group_name?: string;
    meaning?: string;
    meaning_back?: string;
    example?: string;
    example_back?: string;
    hint?: string;
    image_url?: string;
    created_at?: string;
    learned_at?: string | null;
    reminder_at?: string | null;
}

export const getAllFlashCards = async (): Promise<FlashCardData[]> => {
    try {
        const response = await axiosInstance.get(API_BASE_URL);
        return response.data;
    } catch (error) {
        console.error('Error fetching FlashCards:', error);
        throw error;
    }
};

export const getFlashCardById = async (id: number): Promise<FlashCardData> => {
    try {
        const response = await axiosInstance.get(`${API_BASE_URL}/${id}`);
        return response.data;
    } catch (error) {
        console.error(`Error fetching FlashCard with ID ${id}:`, error);
        throw error;
    }
};

export const createFlashCard = async (payload: FlashCardData): Promise<FlashCardData> => {
    try {
        const response = await axiosInstance.post(API_BASE_URL, payload);
        return response.data;
    } catch (error) {
        console.error('Error creating FlashCard:', error);
        throw error;
    }
};

export const updateFlashCard = async (id: number, payload: FlashCardData): Promise<void> => {
    try {
        await axiosInstance.put(`${API_BASE_URL}/${id}`, payload);
    } catch (error) {
        console.error(`Error updating FlashCard with ID ${id}:`, error);
        throw error;
    }
};

export const deleteFlashCard = async (id: number): Promise<void> => {
    try {
        await axiosInstance.delete(`${API_BASE_URL}/${id}`);
    } catch (error) {
        console.error(`Error deleting FlashCard with ID ${id}:`, error);
        throw error;
    }
};
