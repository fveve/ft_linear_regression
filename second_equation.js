let unscalednumbers = []
let numbers
let tempTheta0
let tempTheta1
let learningRate = 0.01
let pair = 0
let prices = []
let maxMileage = 0
let theta0list = []
let theta1list = []

function parseData()
{
	unscalednumbers = []
	numbers = []
	prices = []
	return fetch('http://localhost:8000/data.csv')
		.then ((res) => (res.text()))
		.then((text) => {
			let rows = text.trim().split("\n")
			rows.forEach((value) => {
				let [num, p] = value.split(",")
				num = parseFloat(num)
				p = parseFloat(p)

				if (!isNaN(num))
				{
					if (maxMileage < num)
						maxMileage = num
					unscalednumbers.push(num)
				}
				if (!isNaN(p))
					prices.push(p)
			})
			numbers = unscalednumbers.map(value => value / maxMileage )
		})
				.catch((e) =>console.error("error: "+ e))

		}


function calc_tempTheta() {
	let sum0= 0
	let sum1 = 0

	numbers.forEach((mileage, i) => {
		sum0 += estimatePrice(mileage) - prices[i]
		sum1 += (estimatePrice(mileage) - prices[i]) * mileage
	})
	//console.log(sum0);
	tempTheta0 = learningRate * (1/numbers.length) * sum0
	tempTheta1 = learningRate * (1/numbers.length) * sum1

	return {tempTheta0, tempTheta1}
}



async function run_program()
{
	await parseData()
	for (let iter = 0; iter < 1000; iter++) {
		const {tempTheta0, tempTheta1} = calc_tempTheta()

		theta0 -= tempTheta0
		theta1 -= tempTheta1

		document.getElementById("response").innerHTML = "Theta0:"+ theta0.toFixed(2) +" <br>Theta1: " + theta1.toFixed(2)
	}
	draw_points(theta0, theta1);
	//console.log("list0 : " + theta0list[0]);
	//console.log("list1 : " + theta1list[0]);
}

