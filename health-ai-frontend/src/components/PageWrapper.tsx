import Navbar from "./Navbar";

export default function PageWrapper({ children }: { children: React.ReactNode }) {
  return (
    <div style={{ background: "#F9FAFB", minHeight: "100vh" }}>
      <Navbar />
      <main style={{ maxWidth: 900, margin: "0 auto", padding: 32 }}>
        {children}
      </main>
    </div>
  );
}
