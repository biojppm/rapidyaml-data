## parse benchmark: flow

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-flow-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-flow-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: flow

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-flow-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-flow-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-flow: MB/s](./ryml-bm-parse-flow-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-flow-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-flow: CPU time](./ryml-bm-parse-flow-cmp-cpu_time_ms.png)](./ryml-bm-parse-flow-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                     parse benchmark: flow                                      |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  252.50 |  44.63x | 4363.11% |        137.20 |       0.02x |     -97.76% |
| ryml.ievt_noresize  |  301.14 |  53.23x | 5222.92% |        115.04 |       0.02x |     -98.12% |
| ryml.tree           |  212.80 |  37.61x | 3661.32% |        162.80 |       0.03x |     -97.34% |
| libyaml_arena       |   36.81 |   6.51x |  550.59% |        941.23 |       0.15x |     -84.63% |
| libyaml_arena_reuse |   35.31 |   6.24x |  524.06% |        981.25 |       0.16x |     -83.98% |
| libfyaml_arena      |   27.78 |   4.91x |  391.07% |       1246.99 |       0.20x |     -79.64% |
| yamlcpp_arena       |    5.66 |   1.00x |    0.00% |       6123.55 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

