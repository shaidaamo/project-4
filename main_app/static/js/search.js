const searchBarElement = document.querySelector('#search-bar')
const plantsElements = document.querySelectorAll('.card-grid .card')


function searchfeature(event){
    const input = event.target.value.toLowerCase()

    for(let plant of plantsElements){
        const plantNameElement = plant.querySelector('h3')
        let wantedPlant = plantNameElement.textContent.toLowerCase()

        if(wantedPlant.includes(input)){
            plant.style.display = ''
        }else{
            plant.style.display = 'none'
        }
    }
}

searchBarElement.addEventListener('input',searchfeature)