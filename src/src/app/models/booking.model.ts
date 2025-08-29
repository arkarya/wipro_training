export interface Booking {
  id?: number;
  packageId: number;
  name: string;
  email: string;
  phone: string;
  guests: number;
  startDate: string; // ISO string
  totalPrice?: number;
}
