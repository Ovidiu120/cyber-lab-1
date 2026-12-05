def priority(confidence, impact):
    scores = {"low": 1, "medium": 2, "high": 3}
    score = scores[confidence] * scores[impact]
    return "critical" if score == 9 else "high" if score >= 6 else "medium" if score >= 3 else "low"

def distinct_ports(rows):
    result = {}
    for row in rows:
        result.setdefault((row["src_ip"], row["dst_ip"]), set()).add(int(row["dst_port"]))
    return {key: len(ports) for key, ports in result.items()}
