import pandas as pd
from models.solver import PackingSolver
from models.visualizer import BinVisualizer

def main():
    # 1. Setup Bin and Solver
    bin_size = (100, 100, 100)
    solver = PackingSolver(bin_size)
    visualizer = BinVisualizer(bin_size)

    # 2. Load Data from CSV
    try:
        df = pd.read_csv('data/box_data.csv')
        boxes = df.to_dict('records')
        # Ensure standard keys for the solver
        for b in boxes:
            b['w'], b['h'], b['d'] = b['width'], b['height'], b['depth']
    except FileNotFoundError:
        print("CSV not found. Using dummy data...")
        boxes = [
            {'name': 'Box1', 'w': 50, 'h': 40, 'd': 30},
            {'name': 'Box2', 'w': 30, 'h': 30, 'd': 30},
            {'name': 'Box3', 'w': 20, 'h': 60, 'd': 40}
        ]

    # 3. Solve the packing problem
    print("Calculating optimal stacking order...")
    packed_plan = solver.pack(boxes)

    # 4. Display Results
    for item in packed_plan:
        print(f"Placed {item['name']} at {item['pos']}")

    # 5. Visualize in 3D
    visualizer.render(packed_plan)

if __name__ == "__main__":
    main()