## emit benchmark: style_seqs_flow_outer1000_inner10_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner10_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner10_json: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner10_json: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner10_json-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                    emit benchmark: style_seqs_flow_outer1000_inner10_json                    |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  315.78 |  61.65x | 6065.35% |          0.14 |       0.02x |     -98.38% |
| ryml.tree         |  336.42 |  65.68x | 6468.35% |          0.13 |       0.02x |     -98.48% |
| fyaml_str_reserve |   37.56 |   7.33x |  633.39% |          1.14 |       0.14x |     -86.36% |
| fyaml_str         |   37.68 |   7.36x |  635.66% |          1.14 |       0.14x |     -86.41% |
| fyaml_ostream     |   30.95 |   6.04x |  504.24% |          1.39 |       0.17x |     -83.45% |
| yamlcpp_          |    5.12 |   1.00x |    0.00% |          8.38 |       1.00x |       0.00% |
| rapidjson_        |  516.59 | 100.86x | 9986.08% |          0.08 |       0.01x |     -99.01% |
| jsoncpp_          |   47.90 |   9.35x |  835.20% |          0.90 |       0.11x |     -89.31% |
| nlohmann_         |  224.13 |  43.76x | 4276.08% |          0.19 |       0.02x |     -97.71% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

