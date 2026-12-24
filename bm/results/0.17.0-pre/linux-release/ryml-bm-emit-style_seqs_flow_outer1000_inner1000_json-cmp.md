## emit benchmark: style_seqs_flow_outer1000_inner1000_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner1000_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000_json-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                    emit benchmark: style_seqs_flow_outer1000_inner1000_json                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  353.92 |  82.15x |  8115.25% |         11.00 |       0.01x |     -98.78% |
| ryml.tree         |  275.42 |  63.93x |  6293.02% |         14.14 |       0.02x |     -98.44% |
| fyaml_str_reserve |   21.04 |   4.88x |   388.47% |        185.04 |       0.20x |     -79.53% |
| fyaml_str         |   21.15 |   4.91x |   390.84% |        184.15 |       0.20x |     -79.63% |
| fyaml_ostream     |   18.95 |   4.40x |   339.78% |        205.53 |       0.23x |     -77.26% |
| yamlcpp_          |    4.31 |   1.00x |     0.00% |        903.88 |       1.00x |       0.00% |
| rapidjson_        |  499.06 | 115.84x | 11484.23% |          7.80 |       0.01x |     -99.14% |
| jsoncpp_          |   37.73 |   8.76x |   775.89% |        103.20 |       0.11x |     -88.58% |
| nlohmann_         |  232.40 |  53.95x |  5294.61% |         16.76 |       0.02x |     -98.15% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

