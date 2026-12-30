/** @format */

const fruits = [
  "Apple",
  "Banana",
  "Mango",
  "orange",
  "Pineapple",
  "Kiwi",
  "Fig",
  "JackFruit",
];

console.log(fruits[2]);
console.log(fruits[1]);

for (let i = fruits.length - 1; i >= 0; i--) {
  console.log(fruits[i]);
}

// for (fruit of fruits) {
//   console.log(fruit);
// }


function checkIndices(arr, target) {
  let indices = []

  for (let i = 0; i < arr.length; i++) {
    if (arr[i] === target) {
      indices.push(i)
    }

    if (indices.length === 0) {
      return `${target} is not present in the array`
    }


  }

  return indices
}

console.log(checkIndices([2, 2, 2, 4, 6, 2], 2))




const user_name = "Mohammed haaris" //synchronous code
console.log(user_name)


