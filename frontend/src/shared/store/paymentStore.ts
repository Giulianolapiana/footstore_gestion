import { create } from "zustand";

type PaymentStatus = "idle" | "processing" | "approved" | "rejected" | "error";

interface PaymentState {
  status: PaymentStatus;
  mpPaymentId: number | null;
  statusDetail: string | null;
  setPaymentStatus: (status: PaymentStatus, detail?: string) => void;
  setPaymentId: (paymentId: number | null) => void;
  reset: () => void;
}

export const usePaymentStore = create<PaymentState>((set) => ({
  status: "idle",
  mpPaymentId: null,
  statusDetail: null,
  setPaymentStatus: (status, detail) => set({ status, statusDetail: detail ?? null }),
  setPaymentId: (paymentId) => set({ mpPaymentId: paymentId }),
  reset: () => set({ status: "idle", mpPaymentId: null, statusDetail: null }),
}));
