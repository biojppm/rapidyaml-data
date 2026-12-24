## emit benchmark: style_maps_flow_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_maps_flow_outer1000_inner1000-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_maps_flow_outer1000_inner1000-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_maps_flow_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner1000: MB/s](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_maps_flow_outer1000_inner1000: CPU time](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_maps_flow_outer1000_inner1000-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                     emit benchmark: style_maps_flow_outer1000_inner1000                      |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  317.12 |  65.26x | 6425.90% |         27.70 |       0.02x |     -98.47% |
| ryml.tree         |  400.35 |  82.39x | 8138.70% |         21.94 |       0.01x |     -98.79% |
| fyaml_str_reserve |   14.92 |   3.07x |  207.08% |        588.66 |       0.33x |     -67.43% |
| fyaml_str         |   14.92 |   3.07x |  207.07% |        588.68 |       0.33x |     -67.43% |
| fyaml_ostream     |   14.30 |   2.94x |  194.35% |        614.11 |       0.34x |     -66.03% |
| yamlcpp_          |    4.86 |   1.00x |    0.00% |       1807.62 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

