function fetchData(callback) {
  console.log("Fetching data.......!");
  setTimeout(() => {
    const data = { id: 1, name: "Bob" };
    callback(data);
  }, 3000);
}

fetchData((data) => {
  console.log("Recieved data", data);
});
