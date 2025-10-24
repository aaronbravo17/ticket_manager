import type {Destination} from "../interfaces/Destination.ts";
import type {User} from "../interfaces/User.ts";
import type {ReservationWrite} from "../interfaces/Reservation.ts";

const BASE_URL = "http://127.0.0.1:8000/core/routers/core";
const BASE_URL_TOKEN = "http://127.0.0.1:8000/security/verify_token";

export async function getDestinations() {
    const response = await fetch(`${BASE_URL}/`, {
        method: 'POST',
        body: JSON.stringify({
            model: "destination",
            "filters": [],
            "order_by": ['name']
        }),
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error fetching destinations");
    }

    return await response.json();
}

export async function createDestination(destination: Destination) {
    const response = await fetch(`${BASE_URL}/`, {
        method: 'POST',
        body: JSON.stringify({
            model: "destination",
            model_fields: {
                name: destination.name,
                code: destination.code,
            }
        }),
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error creando destino");
    }

    return await response.json();
}

export async function updateDestination(id: number, destination: Destination) {
    const response = await fetch(`${BASE_URL}/${id}/`, {
        method: 'PUT',
        body: JSON.stringify({
            model: "destination",
            model_fields: {
                name: destination.name,
                code: destination.code,
            }
        }),
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error actualizando destino");
    }

    return await response.json();
}

export async function getDestination(id: number) {
    const response = await fetch(`${BASE_URL}/${id}/?model=destination`, {
        method: 'GET',
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error obteniendo destino");
    }

    return await response.json();
}

export async function getReservation(id: number) {
    const response = await fetch(`${BASE_URL}/${id}/?model=reservation`, {
        method: 'GET',
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error obteniendo destino");
    }

    return await response.json();
}

export async function deleteDestination(id: number) {
    const response = await fetch(`${BASE_URL}/${id}/`, {
        method: 'DELETE',
        body: JSON.stringify({
            model: "destination"
        }),
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (response.status !== 204) {
        throw new Error("Error eliminando destino");
    }

    return true;

}



export async function getReservationsByUser(user: User) {
    const response = await fetch(`${BASE_URL}/`, {
        method: 'POST',
        body: JSON.stringify({
            model: "reservation",
            "filters": [{
                field: "user",
                operator: "equals",
                value: user.id
            }],
        }),
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error fetching destinations");
    }

    return await response.json();
}



export async function getAllReservations() {
    const response = await fetch(`${BASE_URL}/`, {
        method: 'POST',
        body: JSON.stringify({
            model: "reservation",
            "filters": [],
        }),
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error fetching destinations");
    }

    return await response.json();
}



export async function verifyToken() {
    const token = localStorage.getItem("Authorization");
    const response = await fetch(`${BASE_URL_TOKEN}/`, {
        method: 'GET',
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Token ${token}`
        },
    });
    if(!token) {
        throw new Error("Error obteniendo token");
    }

    if (!response.ok) {
        throw new Error("Error fetching destinations");
    }

    return await response.json();
}

export async function createReservation(reservation: ReservationWrite) {
    const response = await fetch(`${BASE_URL}/`, {
        method: 'POST',
        body: JSON.stringify({
            model: "reservation",
            model_fields: {
                user: reservation.user,
                destination: reservation.destination,
                travel_date: reservation.travel_date,
                travel_status: reservation.travel_status,
            }
        }),
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error creando reserva");
    }

    return await response.json();
}

export async function markAsReserved(id: number, reservation: ReservationWrite) {
    const response = await fetch(`${BASE_URL}/${id}/?model=reservation`, {
        method: 'PUT',
        body: JSON.stringify({
            model: "reservation",
            model_fields: {
                user: reservation.user,
                destination: reservation.destination,
                travel_date: reservation.travel_date,
                travel_status: reservation.travel_status,
            }
        }),
        headers: {
            "Content-Type": "application/json",
        },
    });

    if (!response.ok) {
        throw new Error("Error creando reserva");
    }

    return await response.json();
}