from data_loader import DataLoader
from decision_engine import DecisionEngine
from output_writer import write_output


loader = DataLoader()

data = loader.load_all()

engine = DecisionEngine()

results = []

for _, case in data[
    "requests"
].iterrows():

    result = engine.process_case(
        case,
        data["case_scopes"],
        data["deliveries"],
        data["outcomes"],
        data["secondary"]
    )

    results.append(result)

write_output(results)
