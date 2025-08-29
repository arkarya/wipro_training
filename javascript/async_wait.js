async function fetchUser(user_id) {
  try {
    console.log("Fetching user....!");
    const response = await fetch(
      `https://jsonplaceholder.typicode.com/users/${user_id}`
    );
    if (!response.ok) {
      throw new Error(
        "Data fetching failed from the server, Error status : ",
        response.status
      );
    } else return response.json();
  } catch (err) {
    console.error("Error : ", err.message);
  }
}

const user = await fetchUser(1);
console.log(user);
