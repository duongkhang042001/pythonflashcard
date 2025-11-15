import axiosInstance from '../config/axiosInstance';

const API_BASE_URL = '/api/auth';
const SIGN_IN_URL = `${API_BASE_URL}/sign-in`;
const SIGN_UP_URL = `${API_BASE_URL}/sign-up`;
const GOOGLE_SIGN_IN_URL = `${API_BASE_URL}/google/sign-in`;
const GOOGLE_CALLBACK_URL = `${API_BASE_URL}/google/callback`;

interface SignInPayload {
    email: string;
    password: string;
}

interface SignUpPayload {
    name: string;
    email: string;
    password: string;
}

interface UserInfo {
    id: number;
    email: string;
    name: string;
    avatar_url?: string;
}

interface AuthResponse {
    success: boolean;
    message: string;
    user: UserInfo;
    token: string;
    token_type?: string;
    expires_in?: number;
}

interface GoogleCallbackPayload {
    code: string;
    state?: string;
}

export async function signIn(payload: SignInPayload): Promise<AuthResponse> {
    try {
        const response = await axiosInstance.post(SIGN_IN_URL, payload, {
            withCredentials: true
        });
        return response.data;
    } catch (error: any) {
        if (error.response && error.response.data) {
            throw new Error(error.response.data.message || 'Sign in failed');
        }
        throw new Error('Sign in failed');
    }
}

export async function signUp(payload: SignUpPayload): Promise<AuthResponse> {
    try {
        const response = await axiosInstance.post(SIGN_UP_URL, payload, {
            withCredentials: true
        });
        return response.data;
    } catch (error: any) {
        if (error.response && error.response.data) {
            throw new Error(error.response.data.message || 'Sign up failed');
        }
        throw new Error('Sign up failed');
    }
}

export async function getGoogleAuthUrl(): Promise<string> {
    try {
        const response = await axiosInstance.get(GOOGLE_SIGN_IN_URL);
        return response.data.authorization_url;
    } catch (error: any) {
        if (error.response && error.response.data) {
            throw new Error(error.response.data.message || 'Failed to get Google auth URL');
        }
        throw new Error('Failed to get Google auth URL');
    }
}

export async function processGoogleCallback(payload: GoogleCallbackPayload): Promise<AuthResponse> {
    try {
        const response = await axiosInstance.post(GOOGLE_CALLBACK_URL, payload, {
            withCredentials: true
        });
        return response.data;
    } catch (error: any) {
        if (error.response && error.response.data) {
            throw new Error(error.response.data.message || 'Google authentication failed');
        }
        throw new Error('Google authentication failed');
    }
}

