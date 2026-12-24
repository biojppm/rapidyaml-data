## parse benchmark: style_seqs_flow_outer1000_inner10_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-ryml_tree_estimate'>ryml_tree_estimate</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-ryml_tree_estimate"/>

### parse benchmark: style_seqs_flow_outer1000_inner10_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner10_json: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner10_json: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-cmp-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------+
|                     parse benchmark: style_seqs_flow_outer1000_inner10_json                     |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  129.12 |  34.33x |  3333.24% |          0.33 |       0.03x |     -97.09% |
| ryml.ievt_noresize  |  144.52 |  38.43x |  3742.91% |          0.30 |       0.03x |     -97.40% |
| ryml.tree           |  115.42 |  30.69x |  2969.03% |          0.37 |       0.03x |     -96.74% |
| libyaml_arena       |   26.64 |   7.08x |   608.35% |          1.61 |       0.14x |     -85.88% |
| libyaml_arena_reuse |   29.46 |   7.83x |   683.42% |          1.46 |       0.13x |     -87.24% |
| libfyaml_arena      |   16.05 |   4.27x |   326.78% |          2.67 |       0.23x |     -76.57% |
| yamlcpp_arena       |    3.76 |   1.00x |     0.00% |         11.41 |       1.00x |       0.00% |
| rapidjson_arena     |  342.11 |  90.97x |  8996.63% |          0.13 |       0.01x |     -98.90% |
| rapidjson_inplace   |  381.23 | 101.37x | 10036.95% |          0.11 |       0.01x |     -99.01% |
| sajson_arena        |  220.10 |  58.52x |  5752.44% |          0.19 |       0.02x |     -98.29% |
| sajson_inplace      |  217.46 |  57.82x |  5682.41% |          0.20 |       0.02x |     -98.27% |
| jsoncpp_arena       |   35.42 |   9.42x |   841.72% |          1.21 |       0.11x |     -89.38% |
| nlohmann_arena      |   57.93 |  15.40x |  1440.34% |          0.74 |       0.06x |     -93.51% |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
```

