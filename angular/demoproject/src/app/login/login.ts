import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-login',
  imports: [CommonModule, FormsModule],
  templateUrl: './login.html',
  styleUrl: './login.css'
})
export class Login {
  username = "";
  password = "";
  validUser = false;

  validate(){
    if (this.username === "admin" && this.password === "admin"){
      this.validUser = true
      console.log(this.username+ " " + this.password);
    } 
    else {
      this.validUser = false
      console.log(this.username+ " " + this.password);
    }
  }

  names = ["Suresh ", "Naresh", "Rupesh"]
  status = "Error";
  employees = [
    {empid:1001,name:"Karan", dept:"Finance"},
    {empid:1002,name:"Kishan", dept:"Quality"},
    {empid:1003,name:"Aman", dept:"Infra"},
    {empid:1004,name:"Murali", dept:"Quality"},
    {empid:1005,name:"Niran", dept:"Operations"}
  ];
}
