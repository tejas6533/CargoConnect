
const message: string = "Welcome to CargoConnect!";

console.log(message);


document.addEventListener("DOMContentLoaded", () => {

    console.log("CargoConnect TypeScript is working!");

    const currentYear = new Date().getFullYear();

    const yearElement = document.getElementById("current-year");

    if (yearElement) {
        yearElement.textContent = currentYear.toString();
    }

});
