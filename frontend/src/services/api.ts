import axios from 'axios';
import type { AnalysisResponse, HistoryItem, ModelInfoResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const client = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const apiService = {
  /**
   * Uploads an X-ray image and returns diagnostic analysis.
   */
  async analyzeXray(file: File, patientName: string): Promise<AnalysisResponse> {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('patient_name', patientName);

    const response = await client.post<AnalysisResponse>('/api/diagnostic/analyze', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  /**
   * Fetches the complete list of history summaries.
   */
  async getHistory(): Promise<HistoryItem[]> {
    const response = await client.get<HistoryItem[]>('/api/diagnostic/history');
    return response.data;
  },

  /**
   * Fetches detailed diagnosis results for a past diagnostic run.
   */
  async getHistoryDetail(id: string): Promise<AnalysisResponse> {
    const response = await client.get<AnalysisResponse>(`/api/diagnostic/history/${id}`);
    return response.data;
  },

  /**
   * Deletes a diagnostic record.
   */
  async deleteHistoryItem(id: string): Promise<void> {
    await client.delete(`/api/diagnostic/history/${id}`);
  },

  /**
   * Gets details about the YOLO model loading status and capability.
   */
  async getModelInfo(): Promise<ModelInfoResponse> {
    const response = await client.get<ModelInfoResponse>('/api/diagnostic/model-info');
    return response.data;
  },

  /**
   * Returns the full URL to download the report PDF.
   */
  getReportDownloadUrl(id: string): string {
    return `${API_BASE_URL}/api/diagnostic/report/${id}`;
  },

  /**
   * Returns the full image URL by prepending the base URL if needed.
   */
  getImageUrl(urlPath: string): string {
    if (urlPath.startsWith('http://') || urlPath.startsWith('https://')) {
      return urlPath;
    }
    return `${API_BASE_URL}${urlPath}`;
  }
};
