function fetchData() {
  return new Promise((resolve, reject) => {
    console.log("Fetching data....!");
    setTimeout(() => {
      const success = false;
      if (success) {
        data = { id: 1, name: "Alice" };
        resolve(data);
      } else reject("Error in fetching data");
    }, 4000);
  });
}

fetchData()
  .then((result) => {
    console.log("Recieved data is : ", result);
  })
  .catch((err) => {
    console.log("Error-----> ", err);
  });
