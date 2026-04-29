import { create } from "zustand";

interface UiState {
  cartOpen: boolean;
  sidebarOpen: boolean;
  confirmModal: boolean;
  openCart: () => void;
  closeCart: () => void;
  toggleSidebar: () => void;
  openConfirmModal: () => void;
  closeConfirmModal: () => void;
}

export const useUiStore = create<UiState>((set) => ({
  cartOpen: false,
  sidebarOpen: false,
  confirmModal: false,
  openCart: () => set({ cartOpen: true }),
  closeCart: () => set({ cartOpen: false }),
  toggleSidebar: () => set((state) => ({ sidebarOpen: !state.sidebarOpen })),
  openConfirmModal: () => set({ confirmModal: true }),
  closeConfirmModal: () => set({ confirmModal: false }),
}));
