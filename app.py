from flask import Flask, render_template, request, jsonify
import time

from database.Memory import Memory
from database.BucketManager import BucketManager

app = Flask(__name__)

memory_instance = None
bucket_manager_instance = None


def process_file(elements_per_page, bucket_size, filename="words.txt"):
    global memory_instance, bucket_manager_instance

    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
        words = [line.strip() for line in lines if line.strip()]

    total_elements = len(words)
    memory_instance = Memory(elements_per_page=elements_per_page, total_of_elements=total_elements)
    memory_instance.initialize_database()

    bucket_manager_instance = BucketManager(bucket_size=bucket_size, total_of_elements=total_elements)
    bucket_manager_instance.initialize_buckets()

    for word in words:
        current_page, _ = memory_instance.insert_new_element(element=word)
        bucket_manager_instance.insert_reference(index=word, page=current_page)

    collision_rate = (bucket_manager_instance.collisions / total_elements) * 100 if total_elements > 0 else 0
    overflow_rate = (bucket_manager_instance.overflows / bucket_manager_instance.collisions) * 100 if bucket_manager_instance.collisions > 0 else 0
    final_total_buckets = bucket_manager_instance.total_of_buckets + bucket_manager_instance.overflows

    stats = {
        "total_pages": memory_instance.total_of_pages,
        "total_buckets": bucket_manager_instance.total_of_buckets,
        "collisions": bucket_manager_instance.collisions,
        "overflows": bucket_manager_instance.overflows,
        "collision_rate": f"{collision_rate:.2f}%",
        "overflow_rate": f"{overflow_rate:.2f}%",
        "final_total_buckets": final_total_buckets,
        "first_page_content": memory_instance.memory[0].data if memory_instance.total_of_pages > 0 else [],
        "last_page_content": memory_instance.memory[-1].data if memory_instance.total_of_pages > 0 else [],
    }
    return stats


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        elements_per_page = int(request.form.get('pageSize', 50))
        bucket_size = 50
        stats = process_file(elements_per_page=elements_per_page, bucket_size=bucket_size)
        return render_template('index.html', stats=stats)
    
    global memory_instance, bucket_manager_instance
    memory_instance = None
    bucket_manager_instance = None
    return render_template('index.html', stats=None)


# --- NOVA ROTA UNIFICADA PARA AS DUAS BUSCAS ---
@app.route('/perform_search/<word>')
def perform_search(word):
    global bucket_manager_instance, memory_instance
    if not bucket_manager_instance or not memory_instance:
        return jsonify({"error": "Índice não construído"}), 400

    # 1. Busca por Índice
    start_time_index = time.time()
    index_result = bucket_manager_instance.get_reference_by_index(index=word)
    end_time_index = time.time()
    duration_ms_index = (end_time_index - start_time_index) * 1000

    # 2. Busca por Table Scan
    start_time_scan = time.time()
    scan_result = memory_instance.table_scan(element=word)
    end_time_scan = time.time()
    duration_ms_scan = (end_time_scan - start_time_scan) * 1000

    # 3. Combina os resultados
    response_data = {
        "index_search": {
            "found": index_result and index_result.get("page") is not None,
            "page": index_result.get("page"),
            "cost": index_result.get("cost", "N/A"),
            "time": duration_ms_index,
            "time_str": f"{duration_ms_index:.4f} ms"
        },
        "table_scan": {
            "found": scan_result.get("found"),
            "page": scan_result.get("page"),
            "cost": scan_result.get("cost"),
            "time": duration_ms_scan,
            "time_str": f"{duration_ms_scan:.4f} ms"
        }
    }
    return jsonify(response_data)


if __name__ == '__main__':
    app.run(debug=True)