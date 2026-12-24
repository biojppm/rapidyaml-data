## parse benchmark: style_seqs_flow_outer1000_inner1000_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-ryml_tree_estimate'>ryml_tree_estimate</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-ryml_tree_estimate"/>

### parse benchmark: style_seqs_flow_outer1000_inner1000_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-cmp-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------+
|                    parse benchmark: style_seqs_flow_outer1000_inner1000_json                    |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  134.64 |  42.47x |  4146.99% |         28.92 |       0.02x |     -97.65% |
| ryml.ievt_noresize  |  153.42 |  48.39x |  4739.12% |         25.38 |       0.02x |     -97.93% |
| ryml.tree           |  109.51 |  34.54x |  3354.25% |         35.56 |       0.03x |     -97.11% |
| libyaml_arena       |   17.00 |   5.36x |   436.22% |        229.06 |       0.19x |     -81.35% |
| libyaml_arena_reuse |   29.23 |   9.22x |   821.97% |        133.22 |       0.11x |     -89.15% |
| libfyaml_arena      |   14.72 |   4.64x |   364.31% |        264.54 |       0.22x |     -78.46% |
| yamlcpp_arena       |    3.17 |   1.00x |     0.00% |       1228.27 |       1.00x |       0.00% |
| rapidjson_arena     |  387.38 | 122.19x | 12118.92% |         10.05 |       0.01x |     -99.18% |
| rapidjson_inplace   |  406.63 | 128.26x | 12726.20% |          9.58 |       0.01x |     -99.22% |
| sajson_arena        |  212.91 |  67.16x |  6615.70% |         18.29 |       0.01x |     -98.51% |
| sajson_inplace      |  217.87 |  68.72x |  6772.22% |         17.87 |       0.01x |     -98.54% |
| jsoncpp_arena       |   26.09 |   8.23x |   722.83% |        149.27 |       0.12x |     -87.85% |
| nlohmann_arena      |   72.53 |  22.88x |  2187.65% |         53.69 |       0.04x |     -95.63% |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
```

