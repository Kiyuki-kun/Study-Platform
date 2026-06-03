import { Component, OnInit } from '@angular/core';
import { MaterialService } from '../../services/material.service';
import { StudyMaterial } from '../../models/material.model';

@Component({
  selector: 'app-materials',
  templateUrl: './materials.component.html',
  styleUrls: ['./materials.component.css']
})
export class MaterialsComponent implements OnInit {
  materials: StudyMaterial[] = [];
  loading = false;
  searchTerm = '';
  selectedDifficulty = '';

  difficulties = ['beginner', 'intermediate', 'advanced'];

  constructor(private materialService: MaterialService) {}

  ngOnInit() {
    this.loadMaterials();
  }

  loadMaterials() {
    this.loading = true;
    this.materialService.getMaterials(this.searchTerm, this.selectedDifficulty).subscribe(
      response => {
        this.materials = response.results || response;
        this.loading = false;
      },
      error => {
        console.error(error);
        this.loading = false;
      }
    );
  }

  search() {
    this.loadMaterials();
  }

  onDifficultyChange() {
    this.loadMaterials();
  }

  viewMaterial(id: number) {
    this.materialService.recordView(id).subscribe();
  }

  bookmarkMaterial(material: StudyMaterial) {
    this.materialService.toggleBookmark(material.id).subscribe(
      () => {
        material.is_bookmarked = !material.is_bookmarked;
      }
    );
  }
}
