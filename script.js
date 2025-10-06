
 console.log("hellow world!")
//  making A variable

//  var z=15;
//  console.log("z")
//  const x=20;

// let=>we have to change the value it is mutable
// const=>values are Constant,it is immutable
// var=>it is the old version currntly we are not using
 
//  console.log("x")
// let age=20;
// let name='john';
// let student=false;
// let height=null;
// let weight=undefined
// let bignumber=1234456.3647;
// console.log(age)
// let a=3
// let b=5
// let result=a - b
// console.log(result)
// let a=1
// let b='1'
// console.log(a==b)
// let a=1
// let b='1'
// console.log(a=b)
// function=>it is a block of code it written once but it call it multiple Time
// == => it compares the value
// === => it compares value and type
// function anyName(vivek,raja){
//     console.log(vivek +raja)
// }
//  anyName(50,40)
// anyName('z',z )
// for(let i=0;i<10;){
//     i++
//     console.log(i)
// }
// for( let i=1;i<10;i++){
    


//     console.log(n+"*"i+"="+(n*i))
//   for(let i = 1; i <= 100; i++){
//     if(i%2==0){
//         console.log(i,"even number")
//     }
//     else{
//         console.log(i,"0dd number")
//     }

//     }
// Array
// it can store multiple values in single name
    // const arr = {
    // arr.sort((a,b) => a-b)
    // arr.length

    // it shows the size of the array

    // const  arr=[10,23,34,45]
    // constx= arr.slice(1)
    // console.log(arr)
    // constx =arr.push(1)
    // console.log()
// to print the messages and values in javascript

//    arr.push()const arr=[10,15,20,6,5]
// to add one or more elements in the end of the elements

//   objects
// collection of data is stored in key value it does not work with index
// it is also like container of data

// const obj = {
//     name : "user",
//     location : "hyderabad",
//     phone : 523612,
//     obj : {
//         grade : "B",
//         result : {
//             percentage : 65

//         }
//     }
// }
// obj.obj.result.percentage = 80
// console.log(obj)
// console.log('name',obj.name)
// console.log('phone', obj.phone)
//  console.log('gr' , obj.obj.result)

//  alert
// it is used for giving messages,warnings,information
// it is used to display pop up message box

// alert("do you want to delete")
// let val = ("confirm do you want to delete")
// console.log('val',val)

// if(val == True){
//     alert("user want to delete")  
// }
    
// else{
// alert("user added the data")
// }
 
// prompt=>it uses to display the value in pop up box
// parseint=> it is not understanding addition values so at the place of prompt .
// we give parseint now it will be understand

// const val1 = parseIntprompt("enter the val1")
// const val2 = parseIntprompt("enter the val2")
// const op = prompt("enter the operator")
// function calc (value1 , value2, operator){
//     if(operator === "-"){
//         console.log(value1- value2)
//     }
//     else if(operator === "*"){
//         console.log(value1 * value2)
//     }
//     else if(operator === "/"){
//         console.log(value1 / value2)
//     }
//     else if(operator === "+"){
//         console.log(value1 + value2)
//     }
// }
// calc(val1 ,val2 ,op)
// DOM(document obj model)access any element in the page,its a parent like strucure
// to change the web page we can change html
// console.log('dom',document)
// document.body.style.backgroundcolor = "red"
// constx = document.getElementById().style.color = "white"
// console.log('x' ,x)
// constx = document.getElementsByClassName('para')[0].style.backgroundcolor = "blue"
// console.log('class',x)
// // query selector
// // it selects everything like classes and ids and body
// it selects from html
// document.querySelector("body").style.backgroundColor = "yellow"
// document.querySelector('#h-id').style.Color =  "red"
// document.querySelector('.para').style.backgroundColor = "yellow"
// Event
// clicking
// scrolling
// typing
// click

// function handleClick () {
//     console.log("button clicked!")
//     document.querySelector("body").style.backgroundColor = "gray"
// }

// document.querySelector('.btn-1').addEventListener('click',handleClick)
// function anyName(){
//      document.querySelector('#js').innerText="this is a java script"
//     document.querySelector('#js').style.backgroundColor = "red"
// //    document.querySelector('.button').addEventListener('click',anyName) 
    
// }
// document.querySelector('.button').addEventListener('click',anyName)
// // innerhtml
// it cant take h1 Tags
// ES6(ECMA SCRIPT 6)
// LET,CONST,DESTRUCTURING OF ARRAY AND OBJECTS
// REST AND SPREAD OPERATORS
// TEMPLATE LITERALS
// DESTRUCTURING=>TAKING OUT OF AN ELEMENT
// const array = [10,20,30,40,50]
// const [ ,x]=array
// console.log(x)
// const students = {
//     student1 : "lokesh",
//     sudent2 : "ahmed",
//     student3 :"aslam",
// }
// const{student2} = students
// console.log(student2)
// // REST AND SPREAD OPERATORS
// let X = "vivek"
// let company = "datavalley"
// console.log("hellow my nameis",x,and i work atob,company)
// console.log('hellow my name is ${x} and i work at ${company}')
// // SPREAD OPERATORS
// const x= [1,2,3]
// const Y= [4,5,6]
// const com = [...x]
// console.log(com)
// const com = [...x,...y,7,8]
// whenever any elements we have to give 3 dots
// interview question
// REST OPERATORS
// const array = [1,2,3,4,5,6,7,8,9,10]
// const [first,second,...others] = x
// console.log(first,second)
// console.log('rest=',others)
// in left side we have ... is rest
// in right side we have ... is spread

// // #arrow function
// // it is like a es6  hoisting is interview question
// in 
// const anyName = (parameter) => {
//     console.log("parameter",parameter)
// }
// anyName("hellow from anyName")


// function normal(){
//     console.log("he")
// }

// syncronous and asynchronous
// in synchronous it will execute line 
// in asynchronous it will give the Time
// API

// frontend-----API------BACKEND----dB
// BACKEND IS create a api and give it to the frontend


// let x = [10,20,30,40,50];
// for(let i=0;i<3;i++)
// {
//     x.push(x.shift());
// }    
// console.log(x);

let x = [10,20,30,40,50];

Math.min(x);