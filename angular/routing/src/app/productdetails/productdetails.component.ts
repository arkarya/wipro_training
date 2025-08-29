import { Component, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
import { Product } from '../product';
import { ProductService } from '../product.service';

@Component({
  selector: 'app-productdetails',
  templateUrl: './productdetails.component.html',
  styleUrls: ['./productdetails.component.css'],
})
export class ProductdetailsComponent implements OnInit {
  product: Product | undefined;

  constructor(private route: ActivatedRoute, private service: ProductService) {}
  ngOnInit(): void {
    let pId = Number(this.route.snapshot.paramMap.get('id'));
    this.product = this.service.getProductById(pId);
  }
}
