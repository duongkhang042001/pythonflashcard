import axiosInstance from '../config/axiosInstance';

const API_BASE_URL = '/api/sessions';

export interface Card {
    id: number;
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
    hint?: string;
    image_url?: string;
    created_at?: string;
    learned_at?: string;
    reminder_at?: string;
}

export interface Session {
    id: number;
    session_id: number;
    deck_id?: number;
    card?: Card;
}

export interface CreateSessionRequest {
    deck_id: number;
}

export const getSessionCardReview = async (sessionId: number): Promise<Session> => {
    const response = await axiosInstance.get(`${API_BASE_URL}/${sessionId}`);
    return response.data;
};

export const getSessionWithCardReview = async (sessionId: number, cardReviewId?: number): Promise<Session> => {
    let url = `${API_BASE_URL}/${sessionId}`;
    if (cardReviewId) {
        url += `/card-reviews/${cardReviewId}`;
    }
    const response = await axiosInstance.get(url);
    return response.data;
};

export const createSession = async (deckId: number): Promise<Session> => {
    const response = await axiosInstance.post(API_BASE_URL, {
        deck_id: deckId
    });
    return response.data;
};

export const updateCardReviewLevel = async (sessionId: number, cardReviewId: number, level: string): Promise<void> => {
    await axiosInstance.put(`${API_BASE_URL}/${sessionId}/card-reviews/${cardReviewId}`, { level });
};
