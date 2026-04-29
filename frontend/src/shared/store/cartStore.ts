import { create } from "zustand";
import { persist } from "zustand/middleware";

export interface CartItem {
  productoId: number;
  nombre: string;
  precio: number;
  cantidad: number;
  imagenUrl?: string;
}

interface CartState {
  items: CartItem[];
  addItem: (item: CartItem) => void;
  removeItem: (productoId: number) => void;
  clearCart: () => void;
  updateCantidad: (productoId: number, cantidad: number) => void;
  subtotal: () => number;
  costoEnvio: () => number;
  total: () => number;
}

export const useCartStore = create<CartState>()(
  persist(
    (set, get) => ({
      items: [],
      addItem: (item) =>
        set((state) => {
          const existing = state.items.find((entry) => entry.productoId === item.productoId);
          if (existing) {
            return {
              items: state.items.map((entry) =>
                entry.productoId === item.productoId
                  ? { ...entry, cantidad: entry.cantidad + item.cantidad }
                  : entry
              ),
            };
          }
          return { items: [...state.items, item] };
        }),
      removeItem: (productoId) =>
        set((state) => ({
          items: state.items.filter((entry) => entry.productoId !== productoId),
        })),
      clearCart: () => set({ items: [] }),
      updateCantidad: (productoId, cantidad) =>
        set((state) => ({
          items: state.items.map((entry) =>
            entry.productoId === productoId ? { ...entry, cantidad } : entry
          ),
        })),
      subtotal: () =>
        get().items.reduce((total, item) => total + item.precio * item.cantidad, 0),
      costoEnvio: () => 50,
      total: () => get().subtotal() + get().costoEnvio(),
    }),
    {
      name: "cart",
      partialize: (state) => ({ items: state.items }),
    }
  )
);
