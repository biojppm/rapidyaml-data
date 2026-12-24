## parse benchmark: dq-prefixrep128

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-prefixrep128-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-prefixrep128-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-prefixrep128

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-prefixrep128-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-prefixrep128-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefixrep128: MB/s](./ryml-bm-parse-dq-prefixrep128-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-prefixrep128-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefixrep128: CPU time](./ryml-bm-parse-dq-prefixrep128-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-prefixrep128-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                parse benchmark: dq-prefixrep128                                |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  347.65 |  13.85x | 1284.62% |          2.10 |       0.07x |     -92.78% |
| ryml.ievt_noresize  |  284.63 |  11.34x | 1033.60% |          2.57 |       0.09x |     -91.18% |
| ryml.tree           |  287.43 |  11.45x | 1044.78% |          2.54 |       0.09x |     -91.26% |
| libyaml_arena       |  224.98 |   8.96x |  796.04% |          3.25 |       0.11x |     -88.84% |
| libyaml_arena_reuse |  224.03 |   8.92x |  792.27% |          3.27 |       0.11x |     -88.79% |
| libfyaml_arena      |  117.40 |   4.68x |  367.56% |          6.23 |       0.21x |     -78.61% |
| yamlcpp_arena       |   25.11 |   1.00x |    0.00% |         29.13 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

