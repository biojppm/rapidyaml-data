## emit benchmark: style_maps_flow_outer1000_inner100_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner100_json-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner100_json-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner100_json

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner100_json: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner100_json: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner100_json-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                   emit benchmark: style_maps_flow_outer1000_inner100_json                    |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  284.69 |  58.52x | 5751.99% |          2.75 |       0.02x |     -98.29% |
| ryml.tree         |  395.52 |  81.30x | 8030.17% |          1.98 |       0.01x |     -98.77% |
| fyaml_str_reserve |   28.98 |   5.96x |  495.61% |         27.02 |       0.17x |     -83.21% |
| fyaml_str         |   29.22 |   6.01x |  500.58% |         26.80 |       0.17x |     -83.35% |
| fyaml_ostream     |   25.49 |   5.24x |  423.93% |         30.72 |       0.19x |     -80.91% |
| yamlcpp_          |    4.86 |   1.00x |    0.00% |        160.95 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

