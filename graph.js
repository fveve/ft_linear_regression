const graph = document.getElementById("graph")
let pen = graph.getContext("2d")


var bw = 500;

var bh = 500;

var p = 5;

function draw_grid()
{

	draw_axis();
	draw_up_arrow();
	draw_right_arrow();
	draw_hyphens();
}

function draw_axis()
{
	pen.beginPath();

 	pen.moveTo(100.5 + p, p + 100);
	pen.lineTo(100.5 + p, bh + p);

	pen.moveTo(p + 100, 0.5 + bh + p);
    pen.lineTo(bw + p, 0.5 + bh + p);

	pen.strokeStyle = "pink";
	pen.stroke();
}

function draw_up_arrow()
{
	
	pen.moveTo(100.5 + p, 100 + p);
	pen.lineTo(95 , 100 + p + 17);

	pen.moveTo(100.5 + p, 100 + p);
	pen.lineTo(116 , 100 + p + 17);
	pen.strokeStyle = "pink";
	pen.stroke();
}

function draw_right_arrow()
{
	
 	pen.moveTo(bw + p, bh + p);
	pen.lineTo(bw - 12, bh - 2);

	pen.moveTo(bw + p, bh + p);
	pen.lineTo(bw - 12, bh + 12);
	pen.strokeStyle = "pink";
	pen.stroke();
}

function draw_hyphens()
{
	pen.beginPath();
	
	let i = 1750;
	pen.fillStyle = "pink";
	for (var x = 180; x <= bw; x += 80) {

		pen.fillText(i,x,  bh + p + 20);
		pen.moveTo(0.5 + x + p, bh + p);
      	pen.lineTo(0.5 + x + p, bh + p + 10);
		i += 1750;
    }

	i = -1750;
    for (var x = 180; x < bh; x += 80) {
		pen.fillText(i, 66 + p, 0.5 + x + p + 5);
        pen.moveTo(100 + p, 0.5 + x + p);
        pen.lineTo(-p + 100, 0.5 + x + p);
		i -= 1750;
    }
	pen.strokeStyle = "pink";
	pen.stroke();
}

function draw_points(theta0, theta1)
{
	pen.beginPath()
	pen.fillStyle = "pink";
	let {x, y} =scaleTheta(theta0, theta1)
	pen.fillText("+", x, y);
    pen.fill();
	pen.stroke();
	console.log("Plotted θ0=" + theta0 + ", θ1=" + theta1 + " → (" + x + ", " + y + ")")

}

function scaleTheta(theta0, theta1) {

    let x = 100 +(theta0 / 21.9) //to scale: 1750/80 (1 iteration == 20px) 
    let y = bh - Math.abs((theta1 / 21.9))
	

    return { x, y }
}