## parse benchmark: style_seqs_flow_outer1000_inner100_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-ryml_tree_estimate'>ryml_tree_estimate</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-ryml_tree_estimate"/>

### parse benchmark: style_seqs_flow_outer1000_inner100_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner100_json: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner100_json: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-cmp-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------+
|                     parse benchmark: style_seqs_flow_outer1000_inner100_json                    |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  137.47 |  38.52x |  3751.74% |          2.86 |       0.03x |     -97.40% |
| ryml.ievt_noresize  |  152.81 |  42.81x |  4181.31% |          2.57 |       0.02x |     -97.66% |
| ryml.tree           |  121.46 |  34.03x |  3303.06% |          3.24 |       0.03x |     -97.06% |
| libyaml_arena       |   23.11 |   6.48x |   547.60% |         17.00 |       0.15x |     -84.56% |
| libyaml_arena_reuse |   26.00 |   7.29x |   628.54% |         15.11 |       0.14x |     -86.27% |
| libfyaml_arena      |   16.73 |   4.69x |   368.71% |         23.49 |       0.21x |     -78.66% |
| yamlcpp_arena       |    3.57 |   1.00x |     0.00% |        110.11 |       1.00x |       0.00% |
| rapidjson_arena     |  395.78 | 110.89x | 10988.93% |          0.99 |       0.01x |     -99.10% |
| rapidjson_inplace   |  418.08 | 117.14x | 11613.56% |          0.94 |       0.01x |     -99.15% |
| sajson_arena        |  218.10 |  61.11x |  6010.68% |          1.80 |       0.02x |     -98.36% |
| sajson_inplace      |  219.82 |  61.59x |  6058.90% |          1.79 |       0.02x |     -98.38% |
| jsoncpp_arena       |   32.70 |   9.16x |   816.06% |         12.02 |       0.11x |     -89.08% |
| nlohmann_arena      |   69.43 |  19.45x |  1845.33% |          5.66 |       0.05x |     -94.86% |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
```

