export interface TravelPackage {
  id: number;
  title: string;
  location: string;
  price: number;
  durationDays: number;
  description?: string;
  imageUrl?: string;
}
