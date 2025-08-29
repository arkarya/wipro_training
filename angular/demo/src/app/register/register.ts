import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-register',
  imports: [CommonModule],
  templateUrl: './register.html',
  styleUrl: './register.css',
})
export class Register {
  isOn: boolean = false;
  toggle() {
    this.isOn = !this.isOn;
  }
  names = ['Python', 'Devops', 'Angular'];
  employees = [
    { eid: 1, name: 'Nirmal', dept: 'Dev' },
    { eid: 2, name: 'Raghav', dept: 'Testing' },
    { eid: 3, name: 'Ridhima', dept: 'HR' },
    { eid: 4, name: 'Apsara', dept: 'Model' },
    { eid: 5, name: 'Gigachad', dept: 'Aura' },
  ];

  status = 'Completed';
}
