## parse benchmark: dq-prefix1

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-prefix1-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-prefix1-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-prefix1

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-prefix1-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-prefix1-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefix1: MB/s](./ryml-bm-parse-dq-prefix1-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-prefix1-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefix1: CPU time](./ryml-bm-parse-dq-prefix1-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-prefix1-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: dq-prefix1                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  377.49 |  15.55x | 1455.42% |          1.65 |       0.06x |     -93.57% |
| ryml.ievt_noresize  |  312.97 |  12.90x | 1189.57% |          1.99 |       0.08x |     -92.25% |
| ryml.tree           |  302.43 |  12.46x | 1146.13% |          2.06 |       0.08x |     -91.98% |
| libyaml_arena       |  230.10 |   9.48x |  848.11% |          2.70 |       0.11x |     -89.45% |
| libyaml_arena_reuse |  229.63 |   9.46x |  846.15% |          2.71 |       0.11x |     -89.43% |
| libfyaml_arena      |  109.48 |   4.51x |  351.10% |          5.68 |       0.22x |     -77.83% |
| yamlcpp_arena       |   24.27 |   1.00x |    0.00% |         25.62 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

