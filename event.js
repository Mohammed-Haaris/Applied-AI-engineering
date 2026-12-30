/** @format */

// asynchronous
setTimeout(() => {
  console.log("setTimeout Callback");
}); //4
Promise.resolve().then(() => {
  console.log("Promise Resolved");
}); //3

console.log("Start"); //1py
console.log("End"); //2yp
