import { Component, OnInit } from '@angular/core';
import { FormControl, FormGroup, Validators } from '@angular/forms';
import { Product } from '../product';
import { ProductService } from '../product.service';

@Component({
  selector: 'app-register',
  templateUrl: './register.component.html',
  styleUrls: ['./register.component.css'],
})
export class RegisterComponent implements OnInit {
  productForm = new FormGroup({
    id: new FormControl('', [Validators.required, Validators.min(1)]),
    name: new FormControl('', [Validators.required, Validators.minLength(3)]),
    price: new FormControl('', [Validators.required, Validators.min(1)]),
  });

  p: Product = {
    id: 0,
    name: '',
    price: 0,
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
