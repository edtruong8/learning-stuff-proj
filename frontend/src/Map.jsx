import 'leaflet/dist/leaflet.css'
import { MapContainer, TileLayer } from 'react-leaflet'

function Map() {

    // async function getData() { // async, because we're gonna use await (make sure we have data, not a promise)
    //     const response = await fetch('/merged_data.geojson') // http response, not json. Just object from public folder
    //     const data = await response.json()
    //     console.log(data)
    // }

    getData()

    return (
        <MapContainer center={[36.6777, -121.6555]} zoom={12} style={{height: '600px', width: '80%'}}>
            <TileLayer 
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"/>
        </MapContainer>
    )
}

export default Map