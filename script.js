let rates = {
    USD: 130.10,
    EUR: 139.46,
    GBP: 166.84
};

//Chukua live rates ukifungua page

fetch("https://open.er-api.com/v6/latest/USD")
.then(res => res.json())
.then(data => {
    let kes = data.rates.KES;

    // EUR kwenda Ksh = KES/EUR
    rates.USD = kes;
    rates.EUR = kes / data.rates.EUR;
    rates.GBP = kes / data.rates.GBP;
    console.log("Live rates:", rates);
    document.getElementById("live").innerHTML = "Live rate: 1 USD = Ksh" + kes.toFixed(2);
    updateOptions();
})

.catch(() => {
    document.getElementById("live").innerHTML = "Offline - tumetumia rate za zamani";

});

function updateOptions() {
    let sel = document.getElementById("currency");
    sel.options[0].value = rates.USD;
    sel.options[1].value = rates.EUR;
    sel.options[2].value = rates.GBP;
}


function badilisha() {
    let amount = document.getElementById("usd").value;
    let rate = document.getElementById("currency").value;
    let ksh = amount * rate;
    document.getElementById("jibu").innerHTML = "ksh" + ksh.toFixed(2);
}


function rudisha() {
    let ksh = document.getElementById("ksh").value;
    let rate = document.getElementById("currency").value;
    let amount= ksh/rate;
    document.getElementById("jibu2").innerHTML = amount.toFixed(2);
}