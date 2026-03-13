"use client";

import { useRouter } from "next/navigation";
import { FormEvent, ReactNode, useState, useTransition } from "react";

type FormKind = "json" | "form-data";

interface MutationFormProps {
  title: string;
  actionPath: string;
  kind?: FormKind;
  children: ReactNode;
  submitLabel: string;
  successMessage: string;
  helperText?: string;
  nextStepText?: string;
}

export function MutationForm({
  title,
  actionPath,
  kind = "json",
  children,
  submitLabel,
  successMessage,
  helperText,
  nextStepText
}: MutationFormProps) {
  const router = useRouter();
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    const formData = new FormData(form);
    setMessage(null);
    setError(null);

    startTransition(async () => {
      try {
        const options: RequestInit =
          kind === "form-data"
            ? {
                method: "POST",
                body: formData
              }
            : {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(Object.fromEntries(formData.entries()))
              };

        const response = await fetch(actionPath, options);
        const payload = await response.json();
        if (!response.ok) {
          throw new Error(payload.error || payload.detail || "Action failed");
        }
        setMessage(successMessage);
        form.reset();
        router.refresh();
      } catch (err) {
        const text = err instanceof Error ? err.message : "Unexpected error";
        setError(text);
      }
    });
  }

  return (
    <form className="panel form-panel" onSubmit={handleSubmit}>
      <h3>{title}</h3>
      {helperText ? <p className="form-helper">{helperText}</p> : null}
      {children}
      <button type="submit" disabled={isPending}>
        {isPending ? "Working..." : submitLabel}
      </button>
      {message ? (
        <div className="status-callout status-success" aria-live="polite">
          <strong>Success</strong>
          <p>{message}</p>
          {nextStepText ? <p>{nextStepText}</p> : null}
        </div>
      ) : null}
      {error ? (
        <div className="status-callout status-error" aria-live="polite">
          <strong>Action blocked</strong>
          <p>{error}</p>
        </div>
      ) : null}
    </form>
  );
}
