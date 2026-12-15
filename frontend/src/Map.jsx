import 'leaflet/dist/leaflet.css'
import { MapContainer, TileLayer, GeoJSON } from 'react-leaflet'
import { useEffect, useState } from 'react'

function Map() {
    // we use a useState here as opposed to a regular variable because
    // a useState can be used to execute Map() again when the value changes
    // this is important, because when the map first opens, data has not yet
    // been connected to the json. once it is though, thne we reload the map
    // with this data available now. can't be done with a regular variable
    // setGeoData(data) call tells React to update the state (update value of geoData)
    // new value stored in geoData
    // React executes Map() again
    const [geoData, setGeoData] = useState(null)
    // console.log(geoData)
    useEffect( // this will only run only for initial render, with an empty dependency array. not repeatedly
        () => { // arrow function, like lambda in python. this is going to be the first parameter

            // we define getData in here, since we're using it just for this case
            async function getData() { // async, because we're gonna use await (make sure we have data, not a promise)
                const response = await fetch('/merged_data.geojson') // http response, not json. Just object from URL from public folder
                const data = await response.json()
                setGeoData(data)
            }

            getData() // arrow function creates this function and calls it
        },
        [] // the empty dependency array mentioned above
    )
    
    // geoData should be defined now as that json

    return (

        // before it renders, it'll just be something empty. we want to add a loading indicator for the user
        // need a div around everything since React is expecting one "root" element
        <div> 
            {geoData === null ? <p>Loading...</p> : <p>Loaded</p>}

            <MapContainer center={[36.6777, -121.6555]} zoom={12} style={{height: '600px', width: '80%'}}>
                <TileLayer 
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"/>

                {/* creating boundary with the GeoJSON */}
                <GeoJSON data = {geoData}/>
            </MapContainer>

        </div>
    )
}

export default Map