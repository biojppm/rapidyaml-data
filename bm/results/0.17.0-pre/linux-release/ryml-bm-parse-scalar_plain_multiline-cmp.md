## parse benchmark: scalar_plain_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_plain_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_plain_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_plain_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_plain_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_plain_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_plain_multiline: MB/s](./ryml-bm-parse-scalar_plain_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_plain_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_plain_multiline: CPU time](./ryml-bm-parse-scalar_plain_multiline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_plain_multiline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                            parse benchmark: scalar_plain_multiline                             |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  248.29 |  16.54x | 1554.22% |          0.29 |       0.06x |     -93.95% |
| ryml.ievt_noresize  |  249.58 |  16.63x | 1562.85% |          0.29 |       0.06x |     -93.99% |
| ryml.tree           |  233.67 |  15.57x | 1456.80% |          0.31 |       0.06x |     -93.58% |
| libyaml_arena       |  138.04 |   9.20x |  819.69% |          0.52 |       0.11x |     -89.13% |
| libyaml_arena_reuse |  137.91 |   9.19x |  818.84% |          0.52 |       0.11x |     -89.12% |
| libfyaml_arena      |  175.64 |  11.70x | 1070.19% |          0.41 |       0.09x |     -91.45% |
| yamlcpp_arena       |   15.01 |   1.00x |    0.00% |          4.80 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

