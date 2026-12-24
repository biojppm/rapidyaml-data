## emit benchmark: style_maps_flow_outer1000_inner1000_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner1000_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner1000_json: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner1000_json: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner1000_json-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                   emit benchmark: style_maps_flow_outer1000_inner1000_json                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  317.09 |  65.99x | 6498.72% |         27.70 |       0.02x |     -98.48% |
| ryml.tree         |  389.85 |  81.13x | 8013.05% |         22.53 |       0.01x |     -98.77% |
| fyaml_str_reserve |   14.89 |   3.10x |  209.92% |        589.83 |       0.32x |     -67.73% |
| fyaml_str         |   14.97 |   3.12x |  211.51% |        586.82 |       0.32x |     -67.90% |
| fyaml_ostream     |   14.26 |   2.97x |  196.86% |        615.79 |       0.34x |     -66.31% |
| yamlcpp_          |    4.81 |   1.00x |    0.00% |       1827.99 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

