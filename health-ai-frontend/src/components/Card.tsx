// components/Card.tsx

type CardProps = {
  title: string;
  value: string | number;
};

export default function Card({ title, value }: CardProps) {
  return (
    <div style={styles.card}>
      <p style={styles.title}>{title}</p>
      <h2>{value}</h2>
    </div>
  );
}

const styles = {
  card: {
    background: "#fff",
    padding: 20,
    borderRadius: 10,
    boxShadow: "0 4px 12px rgba(0,0,0,0.05)",
    minWidth: 180,
  },
  title: {
    color: "#6B7280",
    marginBottom: 8,
  },
};
