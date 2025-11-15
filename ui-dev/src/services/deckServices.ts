import axiosInstance from '../config/axiosInstance';
import type { FlashCardData } from './flashcardServices';

const API_BASE_URL = '/api/decks';

export interface Desk {
    id: number;
    name: string;
    description: string;
    link?: string;
    style?: string;
    limit?: number;
    max_word?: number;
    created_at: string;
    updated_at: string;
    card_count?: number;
}

export interface DeskDetail extends Desk {
    cards: FlashCardData[];
}

export interface CreateDeskPayload {
    name: string;
    description: string;
    link?: string;
    style?: number;
    limit?: number;
    max_word?: number;
}

export interface UpdateDeskPayload extends CreateDeskPayload {
    id: number;
}

export const getAllDesks = async (): Promise<Desk[]> => {
    try {
        const response = await axiosInstance.get(API_BASE_URL);
        return response.data;
    } catch (error) {
        console.error('Error fetching desks:', error);
        throw error;
    }
};

export const getDeskById = async (id: number): Promise<DeskDetail> => {
    try {
        const response = await axiosInstance.get(`${API_BASE_URL}/${id}`);
        return response.data;
    } catch (error) {
        console.error(`Error fetching desk with ID ${id}:`, error);
        throw error;
    }
};

export const createDesk = async (payload: CreateDeskPayload): Promise<{ id: number }> => {
    try {
        const response = await axiosInstance.post(API_BASE_URL, payload);
        return response.data;
    } catch (error) {
        console.error('Error creating desk:', error);
        throw error;
    }
};

export const updateDesk = async (id: number, payload: CreateDeskPayload): Promise<void> => {
    try {
        await axiosInstance.put(`${API_BASE_URL}/${id}`, payload);
    } catch (error) {
        console.error(`Error updating desk with ID ${id}:`, error);
        throw error;
    }
};

// Delete a desk
export const deleteDesk = async (id: number): Promise<void> => {
    try {
        await axiosInstance.delete(`${API_BASE_URL}/${id}`);
    } catch (error) {
        console.error(`Error deleting desk with ID ${id}:`, error);
        throw error;
    }
};