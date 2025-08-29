// Testing let,var and const mutability and scope.
function variable() {
  let x = 100;
  var y = 200;
  const c = 500;

  while (x % 2 === 0) {
    let a = 50;
    var z = 90;
    x = x + 1;
    y = y + 1;
    // c = c + 1;
    console.log(a);
  }
  //console.log(a);
  console.log(c);
  console.log(z);
  console.log(x);
  console.log(y);
}

variable();

// for of and for in
const numbers = [10, 20, 30, 40, 50];
for (let x in numbers) {
  console.log(x);
}

for (let x of numbers) {
  console.log(x);
}

function fact(n) {
  let i = 1;
  for (let x = 1; x < n; x++) {
    i = i * x;
  }
  console.log("The factorial of : " + n + " is " + i);
}

numbers.forEach(fact); // forEach

const nums = [1, 2, 3, 4, 5];
addition = (a, b) => a + b; //arrow functions
console.log(addition(4, 5));

mapping = nums.map((n) => n * n); //map method
filtering = nums.filter((n) => n % 2 === 0); //filter method
console.log(mapping);
console.log(filtering);

console.log(nums.reduce((a, b) => a + b, 2)); //reduce method

//strings
str = "   This is string      ";
console.log(str);
str[4] = "h";
console.log("li" + str);
console.log(str[5]);
console.log(str.length);
console.log(str.toLowerCase());
console.log(str.toUpperCase());
console.log(str.includes("stri"));
console.log(str.startsWith("this"));
console.log(str.endsWith("string"));
console.log(str.slice(2, 10));
console.log(str.substring(2, 10));
console.log(str.replace(str[4], "z"));
console.log(str.trim());
console.log(str.trimStart());
console.log(str.trimEnd());

//Date
let today = new Date();
console.log(today);

console.log(today.getFullYear());
console.log(today.getDate());
console.log(today.getDay());
console.log(today.getHours());
console.log(today.getMilliseconds());
console.log(today.getMinutes());
console.log(today.getMonth());
console.log(today.getSeconds());

// Formating on dates
console.log(today.toDateString());
console.log(today.toString());
console.log(today.toISOString());
console.log(today.toLocaleString());

// Arithmetic operations  on date
console.log(today.getDate() + 1);

// Array
let names = ["Arjun", "Krishna", "Hanuman"];
let mahabharat = [];
let ramayan = new Array("Ram", "Lakshman", "Hanuman");

mahabharat.push(names);
console.log(mahabharat);
console.log(names);
console.log(names.pop());
console.log(names.shift());
names.unshift("Rishi");
console.log(names);
names.splice(1, 3, "Venkat", "Hari");
console.log(names);
console.log(names.slice(1, 2));
console.log(names.find((x) => x.startsWith("Ven")));
console.log(names.join("-"));
console.log(names.sort());
console.log(names.sort((a, b) => b.localeCompare(a)));
console.log(names.reverse());

// objects
function employee(name, dept, desg) {
  this.name = name;
  this.dept = dept;
  this.desg = desg;
}

let e1 = new employee("hari", "HR", "Senior");
console.log(e1.desg);
e1.salary = 4000;
delete e1.dept;
console.log(Object.keys(e1));
console.log(Object.values(e1));
console.log(Object.entries(e1));
