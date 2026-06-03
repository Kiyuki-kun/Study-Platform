import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import {
  StudyMaterial,
  Subject,
  Tag,
  CreateMaterialRequest
} from '../models/material.model';

@Injectable({
  providedIn: 'root'
})
export class MaterialService {
  private apiUrl = 'http://localhost:8000/api';

  constructor(private http: HttpClient) {}

  // Materials
  getMaterials(search?: string, difficulty?: string, subjectId?: number): Observable<any> {
    let params = new HttpParams();
    if (search) params = params.set('search', search);
    if (difficulty) params = params.set('difficulty', difficulty);
    if (subjectId) params = params.set('subject_id', subjectId.toString());
    
    return this.http.get<any>(`${this.apiUrl}/materials/`, { params });
  }

  getMaterialById(id: number): Observable<StudyMaterial> {
    return this.http.get<StudyMaterial>(`${this.apiUrl}/materials/${id}/`);
  }

  createMaterial(data: CreateMaterialRequest): Observable<StudyMaterial> {
    return this.http.post<StudyMaterial>(`${this.apiUrl}/materials/`, data);
  }

  updateMaterial(id: number, data: Partial<CreateMaterialRequest>): Observable<StudyMaterial> {
    return this.http.put<StudyMaterial>(`${this.apiUrl}/materials/${id}/`, data);
  }

  deleteMaterial(id: number): Observable<any> {
    return this.http.delete(`${this.apiUrl}/materials/${id}/`);
  }

  recordView(id: number): Observable<any> {
    return this.http.post(`${this.apiUrl}/materials/${id}/view/`, {});
  }

  publishMaterial(id: number): Observable<any> {
    return this.http.post(`${this.apiUrl}/materials/${id}/publish/`, {});
  }

  getMyMaterials(): Observable<any> {
    return this.http.get<any>(`${this.apiUrl}/materials/my_materials/`);
  }

  // Subjects
  getSubjects(): Observable<Subject[]> {
    return this.http.get<Subject[]>(`${this.apiUrl}/subjects/`);
  }

  // Tags
  getTags(): Observable<Tag[]> {
    return this.http.get<Tag[]>(`${this.apiUrl}/tags/`);
  }

  // Bookmarks
  getBookmarks(): Observable<any> {
    return this.http.get<any>(`${this.apiUrl}/bookmarks/`);
  }

  toggleBookmark(materialId: number): Observable<any> {
    return this.http.post(`${this.apiUrl}/bookmarks/toggle_bookmark/`, { material_id: materialId });
  }
}
