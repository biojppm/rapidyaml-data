## parse benchmark: seq-url

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-url-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-url-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-url

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-url-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-url-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-url: MB/s](./ryml-bm-parse-seq-url-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-url-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-url: CPU time](./ryml-bm-parse-seq-url-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-url-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: seq-url                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  280.03 |  26.86x | 2586.38% |          2.78 |       0.04x |     -96.28% |
| ryml.ievt_noresize  |  288.95 |  27.72x | 2671.87% |          2.70 |       0.04x |     -96.39% |
| ryml.tree           |  273.06 |  26.19x | 2519.48% |          2.86 |       0.04x |     -96.18% |
| libyaml_arena       |   83.24 |   7.99x |  698.52% |          9.37 |       0.13x |     -87.48% |
| libyaml_arena_reuse |   86.26 |   8.27x |  727.48% |          9.04 |       0.12x |     -87.92% |
| libfyaml_arena      |   86.47 |   8.29x |  729.47% |          9.02 |       0.12x |     -87.94% |
| yamlcpp_arena       |   10.42 |   1.00x |    0.00% |         74.81 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

