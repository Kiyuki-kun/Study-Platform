import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { MaterialsComponent } from './materials.component';

@NgModule({
  declarations: [MaterialsComponent],
  imports: [
    CommonModule,
    FormsModule,
    RouterModule.forChild([
      { path: '', component: MaterialsComponent }
    ])
  ]
})
export class MaterialsModule { }
