
let theta0=0
let theta1=0
let firstTime= 0
let response = document.getElementById("response")

function estimatePrice(mileage) {	
	 return(theta0 + (theta1 * mileage));
}
	
