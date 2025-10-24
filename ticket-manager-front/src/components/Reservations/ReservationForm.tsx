import {useEffect, useState} from "react";
import type {Destination} from "../../interfaces/Destination.ts";
import {createReservation, getDestinations, getReservation} from "../../services/api.ts";
import {useNavigate, useOutletContext, useParams} from "react-router-dom";
import type {User} from "../../interfaces/User.ts";

function ReservationForm() {
    const [destinations, setDestinations] = useState<Destination[]>([]);
    const [loading, setLoading] = useState(true);
    const {user} = useOutletContext<{ user: User }>();
    const navigate = useNavigate();
    const {id} = useParams();
    const [error, setError] = useState<string | null>(null);

    const [formData, setFormData] = useState({
        user: 0,
        destination: 0,
        travel_date: "",
        travel_status: "PEND",
    });
    useEffect(() => {
        if (id) {
            (async () => {
                try {
                    const data = await getReservation(Number(id));
                    setFormData({
                        user: data.user_obj?.id ?? 0,
                        destination: data.destination_obj?.id ?? 0,
                        travel_date: data.travel_date ?? "",
                        travel_status: data.travel_status ?? "PEND",
                    });
                } catch {
                    setError("No se pudo cargar el destino.");
                }
            })();
        }
    }, [id]);

    useEffect(() => {
        async function fetchData() {
            try {
                const data = await getDestinations();
                setDestinations(data.results);
                // eslint-disable-next-line @typescript-eslint/no-unused-vars
            } catch (err) {
                console.log(err);
            } finally {
                setLoading(false);
            }
        }

        fetchData();
    }, []);
    const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
        const { id, value } = e.target;
        setFormData((prev) => ({
            ...prev,
            [id === "inputDate" ? "travel_date" : "destination"]: value,
        }));
    };
    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setLoading(true);
        try {
            const payload = {
                ...formData,
                user: user.id,
                destination: Number(formData.destination),
            };
            console.log(JSON.stringify(payload));
            await createReservation(payload);
            alert("Reserva creada con éxito ✅");
            navigate("/reservations", {state: {refresh: true}});
        } catch (err) {
            console.error(err);
            alert("Error al guardar la reserva ❌");
        } finally {
            setLoading(false);
        }
    };
    return (
        <>

            <div className="row">

                <div className="col-lg-6">
                    <div className="card shadow mb-4">
                        <div className="card-header py-3">
                            <h6 className="m-0 font-weight-bold text-primary">Viaje</h6>
                        </div>
                        <div className="card-body">
                            <form onSubmit={handleSubmit}>
                                <div className="form-group">
                                    <label htmlFor="inputDate">Fecha</label>
                                    <input
                                        type="date"
                                        className="form-control"
                                        id="inputDate"
                                        value={formData.travel_date}
                                        onChange={handleChange}
                                        required
                                    />
                                </div>
                                <div className="form-group">
                                    <label htmlFor="inputState">Estado</label>
                                    <input
                                        type="text"
                                        className="form-control"
                                        id="inputDate"
                                        value={formData.travel_status}
                                        disabled
                                    />
                                </div>
                                <div className="form-group">
                                    <label htmlFor="optionsDestination">Destino</label>
                                    <select
                                        id="optionsDestination"
                                        className="form-control"
                                        value={formData.destination}
                                        onChange={handleChange}
                                        required
                                    >
                                        <option value="">Seleccione un destino</option>
                                        {destinations.map((d) => (
                                            <option key={d.id} value={d.id}>
                                                {d.name}
                                            </option>
                                        ))}
                                    </select>
                                </div>

                                {error && <p className="text-danger">{error}</p>}
                                {!id && (
                                    <button type="submit" className="btn btn-primary"
                                            disabled={loading}>
                                        {loading ? "Guardando..." : "Guardar"}</button>
                                )}
                            </form>
                        </div>
                    </div>
                </div>
            </div>
        </>
    );
}

export default ReservationForm;