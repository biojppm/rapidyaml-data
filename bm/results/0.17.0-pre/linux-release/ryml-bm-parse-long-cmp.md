## parse benchmark: long

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-long-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-long-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: long

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-long-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-long-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-long: MB/s](./ryml-bm-parse-long-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-long-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-long: CPU time](./ryml-bm-parse-long-cmp-cpu_time_ms.png)](./ryml-bm-parse-long-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                     parse benchmark: long                                      |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  508.92 |  34.61x | 3361.34% |          1.57 |       0.03x |     -97.11% |
| ryml.ievt_noresize  |  509.84 |  34.68x | 3367.60% |          1.57 |       0.03x |     -97.12% |
| ryml.tree           |  505.15 |  34.36x | 3335.66% |          1.58 |       0.03x |     -97.09% |
| libyaml_arena       |  182.79 |  12.43x | 1143.21% |          4.38 |       0.08x |     -91.96% |
| libyaml_arena_reuse |  182.10 |  12.39x | 1138.51% |          4.39 |       0.08x |     -91.93% |
| libfyaml_arena      |  185.76 |  12.63x | 1163.39% |          4.31 |       0.08x |     -92.08% |
| yamlcpp_arena       |   14.70 |   1.00x |    0.00% |         54.43 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

