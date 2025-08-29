import { Component, Input } from '@angular/core';
import { Product } from '../products';

@Component({
  selector: 'app-login',
  templateUrl: './login.component.html',
  styleUrls: ['./login.component.css'],
})
export class LoginComponent {
  @Input()
  products: Product[] = [];
}
