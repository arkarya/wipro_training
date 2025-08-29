import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { Product } from '../product';
import { ProductService } from '../product.service';

@Component({
  selector: 'app-display',
  templateUrl: './display.component.html',
  styleUrls: ['./display.component.css'],
})
export class DisplayComponent {
  products: Product[] = [];
  constructor(private router: Router, private service: ProductService) {
    this.products = this.service.getProducts();
  }
  view(p: Product) {
    this.router.navigate(['display', p.id]);
  }
}
