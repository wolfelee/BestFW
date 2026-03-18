import type { LoginRequest, UserCreate } from "@/generated";
import { client } from "@/generated/client.gen";
import { loginUser, logoutUser, registerUser } from "@/generated/sdk.gen";

client.setConfig({
  baseUrl: "",
  credentials: "include",
  throwOnError: true,
});

interface ApiErrorShape {
  detail?: string;
  message?: string;
}

export function getApiErrorMessage(
  error: unknown,
  fallback = "Request failed",
): string {
  if (error instanceof Error) {
    return error.message;
  }

  if (error && typeof error === "object") {
    const apiError = error as ApiErrorShape;
    if (typeof apiError.detail === "string") {
      return apiError.detail;
    }
    if (typeof apiError.message === "string") {
      return apiError.message;
    }
  }

  return fallback;
}

export async function login(body: LoginRequest) {
  return loginUser({ body });
}

export async function register(body: UserCreate) {
  return registerUser({ body });
}

export async function logout() {
  return logoutUser();
}
