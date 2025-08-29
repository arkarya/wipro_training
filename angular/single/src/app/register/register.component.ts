import { Component, EventEmitter, Input, Output } from '@angular/core';
import { Product } from '../products';

@Component({
  selector: 'app-register',
  templateUrl: './register.component.html',
  styleUrls: ['./register.component.css'],
})
export class RegisterComponent {
  @Input()
  products: Product[] = [];

  @Output()
  productSelected = new EventEmitter<Product>();

  select(p: Product) {
    this.productSelected.emit(p);
  }
}
