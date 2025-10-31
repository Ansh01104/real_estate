function getBathValue() {
    var bath = document.getElementById("bath").value; // take the value of bath value
    return bath ? parseInt(bath) : -1;
}

function getBHKValue() {
    var bhk = document.getElementById("bhk").value; //bhk value 
    return bhk ? parseInt(bhk) : -1;
}

function onClickedEstimatePrice() {
    console.log("Estimate price button clicked"); // for estimating the value 

    var sqft = document.getElementById("sqft"); //take the sqft,bhk,bed,location 
    var bhk = getBHKValue(); 
    var bathrooms = getBathValue();
    var location = document.getElementById("location");
    var estPrice = document.getElementById("price");

    var url = "http://127.0.0.1:5000/predict_home_price"; //after you have the value 
// we will used the http post method to fetch the value what we have the value as input eg sqft , area etc from that we will run the model fetch the prediction value 
    $.post(url, {
        total_sqft: parseFloat(sqft.value),
        bhk: bhk,
        bath: bathrooms,
        location: location.value
    }, function(data, status) {
        console.log(data.estimated_price);
        estPrice.innerHTML = data.estimated_price.toString() + " Lakh"; //value in lakh 
        console.log(status);
    });
}




// to load the location from backend , here we are writing in js 
function onPageLoad() { //When the page loads, the function onPageLoad() runs automatically.
    //make a function that takes the loction from get_location_names 
    console.log("document loaded");
    var url = "http://127.0.0.1:5000/get_location_names"; //This points to your Flask server (running locally).

    $.get(url, function(data, status) { //send http get request , so we got the locations , data for location , status to show if succuseded or not 
        console.log("got response for get_location_names request");

        if (data) {
            var locations = data.locations; //Extracts the list of locations (data.locations).
            var uiLocations = document.getElementById("#location");//Selects the HTML element with ID uiLocations (probably a <select> dropdown).Clears it before adding new options.

            $("#location").empty();

            for (var i in locations) {       //Loops through all locations.
                var opt = new Option(locations[i]); //Creates a new dropdown <option> for each.
                $("#location").append(opt);//Adds them into the <select id="uiLocations"> element.
            }


        }
    });
}

window.onload = onPageLoad;
