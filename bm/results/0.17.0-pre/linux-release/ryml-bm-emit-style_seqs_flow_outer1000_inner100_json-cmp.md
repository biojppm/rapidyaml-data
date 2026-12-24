## emit benchmark: style_seqs_flow_outer1000_inner100_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner100_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner100_json: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner100_json: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner100_json-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                    emit benchmark: style_seqs_flow_outer1000_inner100_json                    |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  351.09 |  73.02x |  7201.73% |          1.12 |       0.01x |     -98.63% |
| ryml.tree         |  381.12 |  79.26x |  7826.24% |          1.03 |       0.01x |     -98.74% |
| fyaml_str_reserve |   36.47 |   7.59x |   658.50% |         10.78 |       0.13x |     -86.82% |
| fyaml_str         |   36.37 |   7.56x |   656.32% |         10.81 |       0.13x |     -86.78% |
| fyaml_ostream     |   29.57 |   6.15x |   515.05% |         13.29 |       0.16x |     -83.74% |
| yamlcpp_          |    4.81 |   1.00x |     0.00% |         81.73 |       1.00x |       0.00% |
| rapidjson_        |  528.33 | 109.88x | 10887.64% |          0.74 |       0.01x |     -99.09% |
| jsoncpp_          |   43.80 |   9.11x |   811.02% |          8.97 |       0.11x |     -89.02% |
| nlohmann_         |  233.07 |  48.47x |  4747.29% |          1.69 |       0.02x |     -97.94% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

