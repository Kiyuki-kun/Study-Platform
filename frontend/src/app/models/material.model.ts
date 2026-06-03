export interface Subject {
  id: number;
  name: string;
  description: string;
  created_at: string;
  materials_count: number;
}

export interface Tag {
  id: number;
  name: string;
}

export interface StudyMaterial {
  id: number;
  title: string;
  description: string;
  content: string;
  author: number;
  author_name: string;
  subject: number;
  subject_name: string;
  difficulty: 'beginner' | 'intermediate' | 'advanced';
  tags: Tag[];
  is_published: boolean;
  created_at: string;
  updated_at: string;
  views_count: number;
  is_bookmarked: boolean;
}

export interface CreateMaterialRequest {
  title: string;
  description: string;
  content: string;
  subject: number;
  difficulty: 'beginner' | 'intermediate' | 'advanced';
  tag_ids: number[];
  is_published: boolean;
}

export interface StudentBookmark {
  id: number;
  material: StudyMaterial;
  material_id: number;
  created_at: string;
}
