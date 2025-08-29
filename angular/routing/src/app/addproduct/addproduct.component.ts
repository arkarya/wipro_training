import { Component, OnInit } from '@angular/core';
import { ProductService } from '../product.service';
import { Product } from '../product';

@Component({
  selector: 'app-addproduct',
  templateUrl: './addproduct.component.html',
  styleUrls: ['./addproduct.component.css'],
})
export class AddproductComponent implements OnInit {
  p: Product = {
    id: null,
    name: null,
    price: null,
  };

  products: Product[] = [];
  constructor(private service: ProductService) {}
  ngOnInit(): void {
    this.products = this.service.getProducts();
  }
  addProduct() {
    this.service.saveProduct(this.p);
    this.p = { id: 0, name: '', price: 0 };
  }
}
